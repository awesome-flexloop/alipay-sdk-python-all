#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalTransactionMessageSyncModel(AlipayModel):
    card_id: Optional[str] = None
    chat_id: Optional[str] = None
    intent: Optional[str] = None
    open_id: Optional[str] = None
    principal_id: Optional[str] = None
    session_id: Optional[str] = None
    status: Optional[str] = None
