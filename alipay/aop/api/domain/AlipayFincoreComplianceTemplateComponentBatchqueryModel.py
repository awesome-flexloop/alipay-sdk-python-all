#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceTemplateComponentBatchqueryModel(AlipayModel):
    template_codes: Optional[str] = None
    template_lib_code: Optional[str] = None
