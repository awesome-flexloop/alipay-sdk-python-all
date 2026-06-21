#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtPoQueryModel(AlipayModel):
    demander_purchase_org_id: Optional[str] = None
    po_number_list: Optional[str] = None
    po_view_control: Optional[str] = None
    receiver: Optional[str] = None
    status: Optional[str] = None
    supplier_id: Optional[str] = None
