#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EvaluateIndicate import EvaluateIndicate
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EvalueateItem(AlipayModel):
    evaluate_indicates: Optional[List[EvaluateIndicate]] = None
    evaluate_standard: Optional[str] = None
    evaluate_type: Optional[str] = None
    evalueate_model_img: Optional[str] = None
    evalueate_report_img: Optional[str] = None
    isv_model_id: Optional[str] = None
    isv_model_name: Optional[str] = None
    isv_series_id: Optional[str] = None
    isv_series_name: Optional[str] = None
