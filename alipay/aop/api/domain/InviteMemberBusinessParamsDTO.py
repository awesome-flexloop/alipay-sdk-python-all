#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FundExtInfo import FundExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InviteMemberBusinessParamsDTO(AlipayModel):
    employee_id: Optional[str] = None
    fund_ext_info: Optional[FundExtInfo] = None
    group_id_list: Optional[str] = None
