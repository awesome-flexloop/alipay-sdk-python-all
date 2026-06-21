#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHealthArchiveDeleteModel(AlipayModel):
    chat_id: Optional[str] = None
    data_id: Optional[str] = None
    data_type: Optional[str] = None
    open_id: Optional[str] = None
    session_id: Optional[str] = None
    user_card_no: Optional[str] = None
    user_cert_type: Optional[str] = None
    user_id: Optional[str] = None
