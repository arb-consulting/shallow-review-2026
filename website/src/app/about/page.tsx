import TextPage from "@/components/TextPage";
import { APP_SHORT_TITLE } from "@/constants/app";

export const metadata = {
  title: `About | ${APP_SHORT_TITLE}`,
  description: "About the Shallow Review of Technical AI Safety: scope and authors",
};

export default function Page() {
  return (
    <TextPage page="about" breadcrumb="About" title="About This Review">
      <p className="mt-12 text-sm text-gray-500 italic">
        This website is adapted from the{" "}
        <a
          href="https://github.com/arb-consulting/shallow-review-website"
          target="_blank"
          rel="noopener noreferrer"
          className="text-blue-600 hover:underline"
        >
          2025 review&apos;s website
        </a>
        , made by QURI, Ozzie Gooen and Tomáš Gavenčiak.
      </p>
    </TextPage>
  );
}
