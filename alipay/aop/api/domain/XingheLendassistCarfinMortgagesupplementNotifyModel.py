#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AgreementFullInfo import AgreementFullInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XingheLendassistCarfinMortgagesupplementNotifyModel(AlipayModel):
    agreement_list: Optional[List[AgreementFullInfo]] = None
    apply_no: Optional[str] = None
    lend_apply_no: Optional[str] = None
    mortgage_no: Optional[str] = None
    out_apply_no: Optional[str] = None
    out_lend_apply_no: Optional[str] = None
    supple_file_list: Optional[str] = None
    supplement_list: Optional[str] = None
