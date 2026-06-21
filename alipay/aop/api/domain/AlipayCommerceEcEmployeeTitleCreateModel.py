#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EmployeeTitleDTO import EmployeeTitleDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcEmployeeTitleCreateModel(AlipayModel):
    employee_title_list: Optional[List[EmployeeTitleDTO]] = None
