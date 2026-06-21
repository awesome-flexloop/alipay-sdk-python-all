#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.KoubeiOperationContext import KoubeiOperationContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiItemStateModel(AlipayModel):
    auth_code: Optional[str] = None
    item_id: Optional[str] = None
    memo: Optional[str] = None
    operation_context: Optional[KoubeiOperationContext] = None
    request_id: Optional[str] = None
    state_type: Optional[str] = None
