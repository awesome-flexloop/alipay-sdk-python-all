#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BkdfmacBizActionConsumedAmountDTO import BkdfmacBizActionConsumedAmountDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BkdfmacBizActionConsumedAmountsDTO(AlipayModel):
    biz_action_consumed_amount_list: Optional[List[BkdfmacBizActionConsumedAmountDTO]] = None
    biz_uk_id: Optional[str] = None
