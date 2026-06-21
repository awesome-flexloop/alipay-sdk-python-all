#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BankLogTransferFormNew import BankLogTransferFormNew
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfcenterBanklogtransferCreateModel(AlipayModel):
    bank_log_transfer_form_new: Optional[BankLogTransferFormNew] = None
