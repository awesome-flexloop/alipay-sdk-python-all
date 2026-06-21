#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceRevAmountDTO(AlipayModel):
    bill_no: Optional[str] = None
    no_vat_receiveable_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    no_vat_tax_loss_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    no_vat_tax_loss_rate: Optional[str] = None
    out_bill_no: Optional[str] = None
    receiveable_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    vat_nomal_receiveable_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    vat_nomal_tax_loss_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    vat_nomal_tax_loss_rate: Optional[str] = None
    vat_special_receiveable_amount: Optional[MultiCurrencyMoneyOpenApi] = None
