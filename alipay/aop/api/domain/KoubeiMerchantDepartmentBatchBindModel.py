#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SimpleOperatorModel import SimpleOperatorModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMerchantDepartmentBatchBindModel(AlipayModel):
    auth_code: Optional[str] = None
    dept_id: Optional[str] = None
    dept_type: Optional[str] = None
    operator_list: Optional[List[SimpleOperatorModel]] = None
