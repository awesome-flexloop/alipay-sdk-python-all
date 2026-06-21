#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperateContext import OperateContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiRetailWmsSupplierQueryModel(AlipayModel):
    operate_context: Optional[OperateContext] = None
    supplier_ids: Optional[str] = None
