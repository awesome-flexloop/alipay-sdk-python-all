#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbpFundTool import KbpFundTool
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiTradeKbpaymentPayorderSyncModel(AlipayModel):
    attach: Optional[str] = None
    fee_type: Optional[str] = None
    fund_command_id: Optional[str] = None
    fund_status: Optional[str] = None
    fund_tool_list: Optional[List[KbpFundTool]] = None
    gmt_finish: Optional[str] = None
    out_pay_id: Optional[str] = None
    request_id: Optional[str] = None
    total_fee: Optional[str] = None
