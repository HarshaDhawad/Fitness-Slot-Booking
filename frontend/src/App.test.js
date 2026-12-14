import {render,screen} from "@testing-library/react";
import App from "./App";
beforeEach(()=>{global.fetch=jest.fn().mockResolvedValue({ok:true,status:200,json:async()=>({count:0,results:[]})})});
afterEach(()=>jest.resetAllMocks());
test("renders the booking dashboard and main actions",()=>{render(<App/>);expect(screen.getByRole("heading",{name:/a stronger routine starts here/i})).toBeInTheDocument();expect(screen.getByRole("heading",{name:/book a class/i})).toBeInTheDocument();expect(screen.getByRole("heading",{name:/your bookings/i})).toBeInTheDocument();expect(screen.getByRole("heading",{name:/cancel a booking/i})).toBeInTheDocument()});
