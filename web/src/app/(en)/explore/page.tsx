// Generated pair: (en) and th render the same view with their locale (DPT-PLAN-013 4.2).
import { ExploreView, exploreMetadata, type ExploreProps } from "@/views/explore";

export const generateMetadata = (props: ExploreProps) => exploreMetadata("en", props);

export default function Page(props: ExploreProps) {
  return <ExploreView locale="en" searchParams={props.searchParams} />;
}
