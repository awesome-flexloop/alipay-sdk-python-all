#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdInteractiveprodBatchInitializeModel(AlipayModel):
    batch_biz_id: Optional[str] = None
    commodity_id: Optional[str] = None
    commodity_scene: Optional[str] = None
    data_count: Optional[str] = None
    data_url: Optional[str] = None
    ext_params: Optional[str] = None
    operator_id: Optional[str] = None
    operator_open_id: Optional[str] = None
    task_desc: Optional[str] = None
    task_name: Optional[str] = None
    tenant_id: Optional[str] = None
