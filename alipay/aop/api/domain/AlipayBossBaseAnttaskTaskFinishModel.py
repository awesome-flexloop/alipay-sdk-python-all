#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BusinessId import BusinessId
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossBaseAnttaskTaskFinishModel(AlipayModel):
    actual_work_id: Optional[str] = None
    auth_key: Optional[str] = None
    business_id: Optional[BusinessId] = None
    date_time: Optional[str] = None
    signature: Optional[str] = None
    task_id: Optional[str] = None
