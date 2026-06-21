#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EvaluateIndicateGrade import EvaluateIndicateGrade
from alipay.aop.api.domain.EvaluteIndicateId import EvaluteIndicateId
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EvaluateIndicate(AlipayModel):
    children_ids: Optional[List[EvaluteIndicateId]] = None
    grade_indicates: Optional[List[EvaluateIndicateGrade]] = None
    isv_indicate_desc: Optional[str] = None
    isv_indicate_id: Optional[str] = None
    isv_indicate_img: Optional[str] = None
    isv_indicate_name: Optional[str] = None
