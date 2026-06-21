#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCityfacilitatorVoucherCancelModel(AlipayModel):
    biz_info_ext: Optional[str] = None
    city_code: Optional[str] = None
    operate_time: Optional[str] = None
    ticket_no: Optional[str] = None
    trade_no: Optional[str] = None
