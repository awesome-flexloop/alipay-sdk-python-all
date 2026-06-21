#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceApccenterAlgorithmarchiveDetectModel(AlipayModel):
    platform_algorithm_code: Optional[str] = None
    platform_algorithm_last_iteration_code: Optional[str] = None
    platform_algorithm_source: Optional[str] = None
