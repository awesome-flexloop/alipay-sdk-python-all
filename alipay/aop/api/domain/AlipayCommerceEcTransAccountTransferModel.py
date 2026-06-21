#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TransParticipant import TransParticipant
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcTransAccountTransferModel(AlipayModel):
    account_book_id: Optional[str] = None
    amount: Optional[str] = None
    enterprise_id: Optional[str] = None
    ext_info: Optional[str] = None
    order_title: Optional[str] = None
    out_biz_no: Optional[str] = None
    payee_info: Optional[TransParticipant] = None
    remark: Optional[str] = None
