#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdSignatureTaskQueryModel(AlipayModel):
    biz_product: Optional[str] = None
    order_id: Optional[str] = None
    service_version: Optional[str] = None
    task_id_list: Optional[str] = None
