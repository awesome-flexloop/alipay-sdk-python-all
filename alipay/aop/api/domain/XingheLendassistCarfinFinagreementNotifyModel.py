#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AgreementFile import AgreementFile
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XingheLendassistCarfinFinagreementNotifyModel(AlipayModel):
    agreement_file_list: Optional[List[AgreementFile]] = None
    apply_no: Optional[str] = None
    lend_apply_no: Optional[str] = None
    out_apply_no: Optional[str] = None
    out_lend_apply_no: Optional[str] = None
