#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DivinationBizContextDetail import DivinationBizContextDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechAiDevicePayCallbackModel(AlipayModel):
    biz_context: Optional[DivinationBizContextDetail] = None
    biz_receipt: Optional[str] = None
    device_id: Optional[str] = None
    external_client_id: Optional[str] = None
    external_client_name: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_date: Optional[str] = None
    pay_scene: Optional[str] = None
    request_id: Optional[str] = None
