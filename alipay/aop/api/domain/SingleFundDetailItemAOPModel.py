#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BatchFundItemAOPModel import BatchFundItemAOPModel
from alipay.aop.api.domain.ConsumeRecordAOPModel import ConsumeRecordAOPModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SingleFundDetailItemAOPModel(AlipayModel):
    batch_fund_item_model_list: Optional[List[BatchFundItemAOPModel]] = None
    consume_record: Optional[ConsumeRecordAOPModel] = None
