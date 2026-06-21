#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RetailKbcodeCreateVo import RetailKbcodeCreateVo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiRetailKbcodeCreateModel(AlipayModel):
    code_info_list: Optional[List[RetailKbcodeCreateVo]] = None
    code_template: Optional[str] = None
    code_type: Optional[str] = None
    request_id: Optional[str] = None
