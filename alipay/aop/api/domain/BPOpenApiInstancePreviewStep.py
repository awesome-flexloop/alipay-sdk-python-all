#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.StepUnit import StepUnit
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BPOpenApiInstancePreviewStep(AlipayModel):
    activity_id: Optional[str] = None
    error_msg: Optional[str] = None
    finish_date: Optional[str] = None
    next: Optional[str] = None
    node: Optional[str] = None
    node_name: Optional[str] = None
    source_act_id: Optional[str] = None
    sub_steps: Optional[str] = None
    success: Optional[str] = None
    type: Optional[str] = None
    units: Optional[List[StepUnit]] = None
