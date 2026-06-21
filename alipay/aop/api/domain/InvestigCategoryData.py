#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvestigCategoryData(AlipayModel):
    category: Optional[str] = None
    data_version: Optional[str] = None
    entity_code: Optional[str] = None
    entity_name: Optional[str] = None
    entity_type: Optional[str] = None
    model_result_object: Optional[str] = None
    state: Optional[str] = None
