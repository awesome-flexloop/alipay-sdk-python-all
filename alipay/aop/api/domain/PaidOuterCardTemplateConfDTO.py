#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PaidOuterCardCycleSellConfDTO import PaidOuterCardCycleSellConfDTO
from alipay.aop.api.domain.PaidOuterCardManageUrlConfDTO import PaidOuterCardManageUrlConfDTO
from alipay.aop.api.domain.PaidOuterCardSellingConfDTO import PaidOuterCardSellingConfDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaidOuterCardTemplateConfDTO(AlipayModel):
    cycle_selling_conf: Optional[PaidOuterCardCycleSellConfDTO] = None
    manage_url_conf: Optional[PaidOuterCardManageUrlConfDTO] = None
    open_selling_conf: Optional[PaidOuterCardSellingConfDTO] = None
