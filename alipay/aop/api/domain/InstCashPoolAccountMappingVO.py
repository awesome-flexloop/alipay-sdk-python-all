#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InstAccountDTO import InstAccountDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstCashPoolAccountMappingVO(AlipayModel):
    cash_pool_id: Optional[str] = None
    inst_account: Optional[InstAccountDTO] = None
    main_account: Optional[str] = None
    operator: Optional[str] = None
    parent_inst_account: Optional[InstAccountDTO] = None
