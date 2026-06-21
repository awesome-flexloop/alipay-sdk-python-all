#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IcpAuditInfoList import IcpAuditInfoList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IcpAppletsInfo(AlipayModel):
    attachement_materials: Optional[str] = None
    comment: Optional[str] = None
    icp_audit_infos: Optional[List[IcpAuditInfoList]] = None
    main_category_id: Optional[str] = None
