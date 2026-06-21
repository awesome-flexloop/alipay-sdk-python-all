#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ScenicExtInfo import ScenicExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScenicTicketInfo(AlipayModel):
    auto_check_time: Optional[str] = None
    check_time: Optional[str] = None
    close_time: Optional[str] = None
    enter_way: Optional[str] = None
    ext_info: Optional[List[ScenicExtInfo]] = None
    invalid_dates: Optional[str] = None
    invalid_day_in_week: Optional[str] = None
    picture: Optional[str] = None
    price: Optional[str] = None
    status: Optional[str] = None
    ticket_count: Optional[str] = None
    ticket_goods_id: Optional[str] = None
    ticket_link: Optional[str] = None
    ticket_name: Optional[str] = None
    ticket_no: Optional[str] = None
    ticket_specs: Optional[str] = None
    ticket_type: Optional[str] = None
    ticket_use_code: Optional[str] = None
    ticket_use_pic: Optional[str] = None
    use_end_date: Optional[str] = None
    use_end_time: Optional[str] = None
    use_start_date: Optional[str] = None
    use_start_time: Optional[str] = None
