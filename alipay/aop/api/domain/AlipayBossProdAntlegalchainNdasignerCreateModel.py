#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AntlcSignerRequest import AntlcSignerRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntlegalchainNdasignerCreateModel(AlipayModel):
    app_code: Optional[str] = None
    instl_id: Optional[str] = None
    opr_staff_id: Optional[str] = None
    signer_list: Optional[List[AntlcSignerRequest]] = None
    tenant: Optional[str] = None
