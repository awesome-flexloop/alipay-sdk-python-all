#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExternalPayerInfo(AlipayModel):
    out_inst_card_no: Optional[str] = None
    out_inst_payer_inst_id: Optional[str] = None
    out_payer_account_name: Optional[str] = None
