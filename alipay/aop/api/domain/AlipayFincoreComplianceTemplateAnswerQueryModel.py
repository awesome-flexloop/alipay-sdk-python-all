#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceTemplateAnswerQueryModel(AlipayModel):
    biz_object_def_json: Optional[str] = None
    template_code: Optional[str] = None
    tenant: Optional[str] = None
