import { useRender } from "./hook/useRender";

const App = () => {
  const { document } = useRender();
  return <div dangerouslySetInnerHTML={{ __html: document ?? "" }}></div>;
};

export default App;
