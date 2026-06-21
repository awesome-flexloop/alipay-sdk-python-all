#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperateContext import OperateContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiRetailWmsWarehouseQueryModel(AlipayModel):
    city_code: Optional[str] = None
    operate_context: Optional[OperateContext] = None
    own_type: Optional[str] = None
    owner_id: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    warehouse_code: Optional[str] = None
