#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FileList import FileList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdAltechlegalDepositCreateModel(AlipayModel):
    category_code: Optional[str] = None
    corp_code: Optional[str] = None
    deposit_name: Optional[str] = None
    device_info: Optional[str] = None
    file_list: Optional[List[FileList]] = None
    record_address: Optional[str] = None
    source: Optional[str] = None
