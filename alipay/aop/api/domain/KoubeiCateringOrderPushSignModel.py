#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringOrderPushSignModel(AlipayModel):
    batch_no: Optional[str] = None
    ext_infos: Optional[str] = None
    order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    receipt_code: Optional[str] = None
    receipt_time: Optional[str] = None
    reject_reason_code: Optional[str] = None
    reject_reason_desc: Optional[str] = None
