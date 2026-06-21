#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MemberCardTemplateAuxiliaryItem import MemberCardTemplateAuxiliaryItem
from alipay.aop.api.domain.MemberCardTemplateHeaderConfig import MemberCardTemplateHeaderConfig
from alipay.aop.api.domain.MemberCardTemplateOperationItem import MemberCardTemplateOperationItem
from alipay.aop.api.domain.MemberCardTemplateSecondaryItem import MemberCardTemplateSecondaryItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MemberCardTemplateConfig(AlipayModel):
    auxiliary_item_list: Optional[List[MemberCardTemplateAuxiliaryItem]] = None
    header: Optional[MemberCardTemplateHeaderConfig] = None
    operation_item_list: Optional[List[MemberCardTemplateOperationItem]] = None
    secondary_item_list: Optional[List[MemberCardTemplateSecondaryItem]] = None
