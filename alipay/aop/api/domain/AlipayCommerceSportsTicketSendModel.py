#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsTicketSendModel(AlipayModel):
    biz_no: Optional[str] = None
    city_code: Optional[str] = None
    discipline: Optional[str] = None
    discipline_en: Optional[str] = None
    end_time: Optional[str] = None
    ext_info: Optional[str] = None
    send_time: Optional[str] = None
    source: Optional[str] = None
    start_time: Optional[str] = None
    user_id: Optional[str] = None
    user_open_id: Optional[str] = None
    venue_id: Optional[str] = None
    venue_name: Optional[str] = None
    venue_name_en: Optional[str] = None
