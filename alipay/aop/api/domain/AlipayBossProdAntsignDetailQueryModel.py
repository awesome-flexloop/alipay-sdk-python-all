#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntsignDetailQueryModel(AlipayModel):
    app_name: Optional[str] = None
    biz_no: Optional[str] = None
    business_line_code: Optional[str] = None
    scene_code: Optional[str] = None
    sign_flow_id: Optional[str] = None
    sign_task_id: Optional[str] = None
    tenant: Optional[str] = None
