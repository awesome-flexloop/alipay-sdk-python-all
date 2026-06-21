#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataBillAccountbookereceiptQueryModel(AlipayModel):
    agreement_no: Optional[str] = None
    agreement_type: Optional[str] = None
    file_id: Optional[str] = None
    secure: Optional[str] = None
