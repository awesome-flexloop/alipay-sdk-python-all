#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperatorModifyVO import OperatorModifyVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAuthOperatorInfoModifyModel(AlipayModel):
    modify_vo: Optional[OperatorModifyVO] = None
    operator_id: Optional[str] = None
    tenant_id: Optional[str] = None
