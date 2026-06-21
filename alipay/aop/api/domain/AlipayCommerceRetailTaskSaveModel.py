#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRetailTaskSaveModel(AlipayModel):
    base_info: Optional[str] = None
    benefit: Optional[str] = None
    bonus_rule: Optional[str] = None
    completed_rule: Optional[str] = None
    delivery_rule: Optional[str] = None
    limit_rule: Optional[str] = None
    operate_type: Optional[str] = None
    show_rule: Optional[str] = None
    task_action: Optional[str] = None
