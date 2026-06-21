#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalExaminationCategorylistQueryModel(AlipayModel):
    category_id: Optional[str] = None
    category_state: Optional[str] = None
    category_type: Optional[str] = None
    query_type: Optional[str] = None
