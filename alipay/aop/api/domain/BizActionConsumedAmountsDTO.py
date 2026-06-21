#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BizActionComsumedAmountDTO import BizActionComsumedAmountDTO
from alipay.aop.api.domain.BizActionConsumedAmountDTO import BizActionConsumedAmountDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BizActionConsumedAmountsDTO(AlipayModel):
    biz_action_consumed_amount_list: Optional[List[BizActionConsumedAmountDTO]] = None
    biz_action_consumed_amounts: Optional[List[BizActionComsumedAmountDTO]] = None
    biz_uk_id: Optional[str] = None
