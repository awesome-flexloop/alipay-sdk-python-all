#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SalaryDataDetail import SalaryDataDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIssalaryDataUploadModel(AlipayModel):
    data_day: Optional[str] = None
    salary_data: Optional[List[SalaryDataDetail]] = None
