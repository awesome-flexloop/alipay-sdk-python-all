#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiSalesKbsalesShopSyncModel(AlipayModel):
    action: Optional[str] = None
    action_mode: Optional[str] = None
    data_source: Optional[str] = None
    data_version: Optional[str] = None
    ext_info: Optional[str] = None
    external_shop_id: Optional[str] = None
    order_id: Optional[str] = None
    relation_type: Optional[str] = None
    scene: Optional[str] = None
    shop_id: Optional[str] = None
    status: Optional[str] = None
    task_id: Optional[str] = None
