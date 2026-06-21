#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PucExternalOrderDetailInfo(AlipayModel):
    billkey: Optional[str] = None
    biz_type: Optional[str] = None
    charge_inst: Optional[str] = None
    external_biz_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    sub_biz_type: Optional[str] = None
    trade_no: Optional[str] = None
