#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PayForPrivilegeCardTemplateAuxiliaryItem import PayForPrivilegeCardTemplateAuxiliaryItem
from alipay.aop.api.domain.PayForPrivilegeCardTemplateHeaderConfig import PayForPrivilegeCardTemplateHeaderConfig
from alipay.aop.api.domain.PayForPrivilegeCardTemplateOperationItem import PayForPrivilegeCardTemplateOperationItem
from alipay.aop.api.domain.PayForPrivilegeCardTemplateSecondaryItem import PayForPrivilegeCardTemplateSecondaryItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayForPrivilegeCardTemplateConfig(AlipayModel):
    auxiliary_item_list: Optional[List[PayForPrivilegeCardTemplateAuxiliaryItem]] = None
    header: Optional[PayForPrivilegeCardTemplateHeaderConfig] = None
    operation_item_list: Optional[List[PayForPrivilegeCardTemplateOperationItem]] = None
    secondary_item_list: Optional[List[PayForPrivilegeCardTemplateSecondaryItem]] = None
