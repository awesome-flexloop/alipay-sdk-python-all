#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ModifyStandardInfo import ModifyStandardInfo
from alipay.aop.api.domain.StandardInfo import StandardInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ModifyStandardDetailInfo(AlipayModel):
    add_standard_list: Optional[List[StandardInfo]] = None
    delete_standard_id_list: Optional[str] = None
    modify_standard_list: Optional[List[ModifyStandardInfo]] = None
