#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreditPayAssetBaseVO import CreditPayAssetBaseVO
from alipay.aop.api.domain.CreditPayCompensateDetailVO import CreditPayCompensateDetailVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPayGuaranteeAssetVO(AlipayModel):
    base_info: Optional[CreditPayAssetBaseVO] = None
    compensate_detail: Optional[CreditPayCompensateDetailVO] = None
    guar_term: Optional[str] = None
    guar_term_type: Optional[str] = None
