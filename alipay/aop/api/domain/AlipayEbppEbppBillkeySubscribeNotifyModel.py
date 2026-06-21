#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppEbppBillkeySubscribeNotifyModel(AlipayModel):
    alipay_join_no: Optional[str] = None
    billkey: Optional[str] = None
    city_code: Optional[str] = None
    inst_join_no: Optional[str] = None
    join_fail_reason: Optional[str] = None
    join_result: Optional[str] = None
    province_code: Optional[str] = None
