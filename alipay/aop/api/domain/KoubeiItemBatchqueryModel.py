#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.KoubeiOperationContext import KoubeiOperationContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiItemBatchqueryModel(AlipayModel):
    auth_code: Optional[str] = None
    item_ids: Optional[str] = None
    operation_context: Optional[KoubeiOperationContext] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
