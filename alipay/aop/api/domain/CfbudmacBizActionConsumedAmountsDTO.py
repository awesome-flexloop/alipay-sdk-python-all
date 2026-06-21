#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CfbudmacBizActionConsumedAmountDTO import CfbudmacBizActionConsumedAmountDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CfbudmacBizActionConsumedAmountsDTO(AlipayModel):
    biz_action_consumed_amount_list: Optional[List[CfbudmacBizActionConsumedAmountDTO]] = None
    biz_uk_id: Optional[str] = None
