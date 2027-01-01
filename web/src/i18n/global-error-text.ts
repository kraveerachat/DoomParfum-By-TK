/** Text of app/global-error.tsx, which cannot rely on a locale and so shows both languages. */
type Pair = { readonly en: string; readonly th: string };
export type GlobalErrorText = { readonly notice: Pair | null; readonly title: Pair; readonly text: Pair };

export const GLOBAL_ERROR: GlobalErrorText = {
  notice: null,
  title: { en: "This mock could not be shown", th: "ไม่สามารถแสดงการจำลองนี้ได้" },
  text: { en: "The local app failed to render. No data was sent anywhere.", th: "แอปในเครื่องแสดงผลไม่สำเร็จ ไม่มีข้อมูลถูกส่งออกไปที่ใด" },
};
