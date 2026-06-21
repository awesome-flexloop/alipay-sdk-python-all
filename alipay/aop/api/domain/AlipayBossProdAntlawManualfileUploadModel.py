#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContractFileVO import ContractFileVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntlawManualfileUploadModel(AlipayModel):
    biz_code: Optional[str] = None
    file_list: Optional[List[ContractFileVO]] = None
    request_token: Optional[str] = None
    source_sys: Optional[str] = None
    time_stamp: Optional[str] = None
