#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ReceiptBizData import ReceiptBizData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotReceiptSendModel(AlipayModel):
    alipay_uid: Optional[str] = None
    biz_app_id: Optional[str] = None
    biz_data: Optional[ReceiptBizData] = None
    biztid: Optional[str] = None
    pay_channel: Optional[str] = None
    pid: Optional[str] = None
    smid: Optional[str] = None
    source: Optional[str] = None
