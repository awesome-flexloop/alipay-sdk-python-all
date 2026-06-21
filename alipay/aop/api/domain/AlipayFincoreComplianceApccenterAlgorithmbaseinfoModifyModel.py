#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceApccenterAlgorithmbaseinfoModifyModel(AlipayModel):
    platform_algorithm_code: Optional[str] = None
    platform_algorithm_create_time: Optional[str] = None
    platform_algorithm_desc: Optional[str] = None
    platform_algorithm_last_iteration_code: Optional[str] = None
    platform_algorithm_last_iteration_op_user_emp_no: Optional[str] = None
    platform_algorithm_modify_time: Optional[str] = None
    platform_algorithm_name: Optional[str] = None
    platform_algorithm_owner_emp_no: Optional[str] = None
    platform_algorithm_source: Optional[str] = None
    platform_algorithm_status: Optional[str] = None
