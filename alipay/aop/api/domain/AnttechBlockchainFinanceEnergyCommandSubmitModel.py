#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CommandContent import CommandContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceEnergyCommandSubmitModel(AlipayModel):
    command_content: Optional[CommandContent] = None
    entity_id: Optional[str] = None
    function_type: Optional[str] = None
    product_agreement_code: Optional[str] = None
    request_id: Optional[str] = None
    scheduler_flag: Optional[str] = None
    scheduler_time: Optional[str] = None
