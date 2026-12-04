// Optional authoring tool. The public website does not load this package.
import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const { Presentation, PresentationFile } = await import(process.env.ARTIFACT_MODULE || '@oai/artifact-tool');
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const output = path.dirname(root);
const project = path.dirname(output);
const staging = path.join(project, 'work', 'slides');
await fs.mkdir(staging, { recursive: true });

const colors = { paper: '#F7F7F2', ink: '#18201E', muted: '#59635F', blue: '#214BD5' };
const font = 'Arial';
const presentation = Presentation.create({ slideSize: { width: 1280, height: 720 } });

function text(slide, value, left, top, width, height, size = 24, color = colors.ink, bold = false) {
  const shape = slide.shapes.add({
    geometry: 'textbox', position: { left, top, width, height },
    fill: 'none', line: { fill: 'none', width: 0 },
  });
  shape.text = value;
  shape.text.style = { fontFamily: font, fontSize: `${size}pt`, color, bold };
  return shape;
}

function slide(title, index, note) {
  const page = presentation.slides.add();
  page.background.fill = colors.paper;
  text(page, title, 64, 47, 1150, 85, 34);
  text(page, 'Ruslan Rakhimov · TSIS 01 · Рабочая версия', 64, 664, 850, 25, 11, colors.muted);
  text(page, String(index).padStart(2, '0'), 1160, 664, 55, 25, 11, colors.muted);
  page.speakerNotes.text = note;
  return page;
}

function item(page, heading, description, x, y, width = 500) {
  text(page, heading, x, y, width, 38, 21, colors.ink, true);
  text(page, description, x, y + 46, width, 94, 18, colors.muted);
}

const cover = slide('Персональный сайт', 1,
  'Презентация локального прототипа, не финальная защита опубликованного сайта. Источники: задание TSIS 01, предоставленный Ruslan CV.pdf и явное сообщение владельца об образовании. После публикации обновить статус и URL.');
text(cover, 'Ruslan\nRakhimov', 64, 175, 550, 205, 58);
text(cover, 'Information Systems · KBTU\nSoftware Engineering · TSIS 01', 68, 424, 520, 85, 21, colors.muted);
cover.images.add({ blob: new Uint8Array(await fs.readFile(path.join(output, 'preview-desktop.png'))), contentType: 'image/png', alt: 'Локальный прототип персонального сайта', fit: 'contain', position: { left: 635, top: 176, width: 580, height: 405 } });

const requirements = slide('Требования и границы', 2,
  'Источник: задание, страницы 18–19, 26–29, 34–35. Точный baseline: docs/requirements.json. Всего 10 FR, 8 NFR, 6 user stories, 18 AC. Никакие преподавательские одобрения не заявляются.');
text(requirements, 'RU / KK / EN', 64, 181, 560, 85, 47, colors.blue);
text(requirements, 'Одинаковое содержание\nна трёх языках', 68, 285, 495, 100, 24);
text(requirements, 'Компьютер и телефон\nБесплатный InfinityFree\nОригинальный личный контент', 68, 416, 495, 135, 20, colors.muted);
item(requirements, '10 функциональных требований', 'Образование, проекты, опыт, интересы, планы, контакты и навигация.', 674, 185, 520);
item(requirements, '8 требований к качеству', 'Адаптивность, доступность, приватность, безопасность и поддерживаемость.', 674, 345, 520);
text(requirements, 'Без регистрации, базы данных и контактной формы', 674, 542, 520, 75, 19, colors.blue);

const design = slide('Содержание и дизайн', 3,
  'Скриншот реального локального сайта, казахская версия при ширине 390px. Источники контента: CV и сообщение владельца. Телефон, Telegram, полный CV и личные документы не публикуются. Хобби и будущие планы ожидают ответа.');
item(design, 'Проверяемые источники', 'Четыре проекта и опыт из CV. Ссылки ведут к оригинальным работам.', 64, 185, 660);
item(design, 'Собственный визуальный стиль', 'Типографика, светлый фон и геометрия Audar. Без чужих фото и логотипов.', 64, 349, 660);
text(design, 'Хобби и будущие планы уточняются у владельца', 64, 543, 660, 60, 19, colors.blue);
design.images.add({ blob: new Uint8Array(await fs.readFile(path.join(output, 'preview-mobile.png'))), contentType: 'image/png', alt: 'Казахская мобильная версия', fit: 'contain', position: { left: 866, top: 145, width: 262, height: 488 } });

const architecture = slide('Архитектура', 4,
  'Редактируемая компонентная схема. Полная Mermaid-схема находится в docs/diagrams/components.mmd. Сайт статический. InfinityFree показан как целевой хостинг, фактическая публикация ещё не выполнена.');
const boxes = [];
for (const [left, label] of [[64, 'profile.json'], [369, 'Python build'], [674, 'RU / KK / EN HTML']]) {
  const box = architecture.shapes.add({ geometry: 'rect', position: { left, top: 218, width: 245, height: 110 }, fill: '#E8EDFA', line: { fill: '#AFBDDF', width: 1 } });
  box.text = label;
  box.text.style = { fontFamily: font, fontSize: '20pt', color: colors.ink, alignment: 'center', verticalAlignment: 'middle' };
  boxes.push(box);
}
for (let i = 0; i < 2; i++) architecture.shapes.connect(boxes[i], boxes[i + 1], { kind: 'straight', fromSide: 'right', toSide: 'left', line: { fill: colors.blue, width: 2 }, tail: { type: 'triangle', width: 'sm', length: 'sm' } });
text(architecture, 'Общие CSS и JavaScript', 64, 383, 550, 50, 23);
text(architecture, 'JavaScript улучшает меню и сохраняет раздел при смене языка. Основной контент доступен без него.', 64, 449, 550, 116, 20, colors.muted);
text(architecture, 'InfinityFree', 760, 385, 430, 50, 28, colors.blue);
text(architecture, 'Целевой хостинг\nHTTPS-публикация ожидается', 760, 450, 430, 100, 20, colors.muted);

const workflow = slide('История разработки и работа с ИИ', 5,
  'Фактические коммиты: b4673a3 baseline, 1fa00c8 первая пригодная реализация, ac2e84f проверка и исправления. AI Evidence содержит доступный подлинный снимок диалога. Требуемые шесть полных технических обменов ещё не собраны.');
item(workflow, 'Итерация 1', 'Требования, приватность, дизайн и рабочие страницы на трёх языках.', 64, 183, 520);
item(workflow, 'Итерация 2', 'Браузерные сценарии, контраст, ревью и материалы для сдачи.', 675, 183, 520);
text(workflow, 'ИИ помогает создавать код. Результаты проверяются отдельно.', 64, 389, 1125, 80, 29, colors.blue);
text(workflow, 'Сохранены исходники первой версии и реальные сообщения. Полный журнал минимум шести содержательных обменов нужно дополнить.', 64, 509, 1090, 90, 21, colors.muted);

const quality = slide('Проверки качества', 6,
  'Источники: docs/python-results.json, browser-results.json, axe-results.json и lighthouse-results.json. Локальная среда HTTP. 3 языка × 4 ширины × 2 движка = 24 комбинации. Это не физический телефон и не проверка хостинга.');
item(quality, '20 Python-проверок', 'Контент, ссылки, структура, приватность, сборка и готовность к релизу.', 64, 181, 520);
item(quality, 'Chromium и WebKit', '24 сочетания языка, ширины экрана и движка. Переходы, меню и клавиатура.', 675, 181, 520);
item(quality, 'axe: 0 найденных нарушений', 'Автоматический аудит трёх языков в выбранных наборах правил WCAG.', 64, 383, 520);
item(quality, '9 внешних ссылок: HTTP 200', 'Доступность источников проверена. Отдельный пользовательский тест ещё нужен.', 675, 383, 520);

const fixes = slide('Проблемы и исправления', 7,
  'См. docs/review.md. Контраст номеров был 3.53/3.96 при норме 4.5; цвет исправлен. Тест релиза больше не предполагает, что данные навсегда останутся неутверждёнными. WebKit проверен через macOS Option+Tab.');
item(fixes, 'Недостаточный контраст', 'Номера проектов стали темнее. Повторная проверка пройдена.', 64, 183, 520);
item(fixes, 'Условие теста релиза', 'Проверка учитывает фактическое согласование контента и публичный URL.', 675, 183, 520);
item(fixes, 'Клавиатура в WebKit', 'Скорректирован сценарий под Option+Tab в macOS, без лишних tabindex.', 64, 389, 520);
item(fixes, 'Доступные названия ссылок', 'В названия RU, KK и EN включён видимый текст переключателей.', 675, 389, 520);

const launch = slide('Подготовка к публикации', 8,
  'Фактический статус: локальный прототип. Публичный URL отсутствует. Перед защитой обновить этот слайд URL, датой и финальным commit SHA после реальной публикации и повторных проверок. Не выдавать черновик за финальную сдачу.');
text(launch, 'Сайт реализован\nи проверен локально', 64, 183, 590, 160, 38, colors.blue);
text(launch, 'Публичный HTTPS URL\nожидает InfinityFree', 64, 414, 550, 95, 25, colors.muted);
item(launch, 'Уточнение контента', 'Хобби, планы, курс и финальная проверка казахского текста.', 711, 184, 490);
item(launch, 'Проверка с другим человеком', 'Реальные наблюдения, обратная связь преподавателя и полный AI Evidence.', 711, 345, 490);
text(launch, 'Загрузка, HTTPS и повторные тесты на хостинге', 711, 539, 490, 80, 21, colors.ink, true);

for (const [index, page] of presentation.slides.items.entries()) {
  const image = await presentation.export({ slide: page, format: 'png', scale: 1 });
  await fs.writeFile(path.join(staging, `slide-${index + 1}.png`), new Uint8Array(await image.arrayBuffer()));
}
const candidate = path.join(staging, 'candidate.pptx');
await (await PresentationFile.exportPptx(presentation)).save(candidate);
if (!process.env.PRESENTATION_SKILL_DIR || !process.env.RUNTIME_PYTHON) {
  throw new Error('Set PRESENTATION_SKILL_DIR and RUNTIME_PYTHON to run the required finalizer');
}
const skill = process.env.PRESENTATION_SKILL_DIR;
const { finalizePresentation } = await import(pathToFileURL(path.join(skill, 'container_tools/artifact_tool_utils.mjs')).href);
const validationOutput = path.join(staging, 'final');
await fs.mkdir(validationOutput, { recursive: true });
const validated = path.join(validationOutput, `validated-${Date.now()}.pptx`);
await finalizePresentation({
  workspaceDir: project, candidatePath: candidate,
  finalPath: validated,
  pythonExecutable: process.env.RUNTIME_PYTHON,
  integrityValidatorPath: path.join(skill, 'container_tools/inspect_presentation_package_integrity.py'),
  layoutValidatorPath: path.join(skill, 'container_tools/inspect_presentation_layout_geometry.py'),
  layoutArgs: ['--expected-slide-size-emu', '12192000,6858000', '--validate-heading-fit'],
  explicitTotalSlideCount: 8, requiredNativeTableOwnerSlides: [], requiredNativeChartOwnerSlides: [],
  fontPolicy: { basis: 'design', families: [font] },
  verifyArtifactToolImport: true,
  receiptPath: path.join(staging, path.basename(validated) + '.validation.json'),
});
await fs.copyFile(validated, path.join(output, '05_presentation.pptx'));
console.log('Created and validated 05_presentation.pptx with 8 editable slides.');
