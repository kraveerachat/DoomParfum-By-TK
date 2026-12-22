// Generated pair: (en) and th render the same view with their locale (DPT-PLAN-013 4.2).
import { DetailView, detailMetadata, type DetailProps } from "@/views/detail";

export const generateMetadata = (props: DetailProps) => detailMetadata("th", props);

export default function Page(props: DetailProps) {
  return <DetailView locale="th" params={props.params} />;
}
