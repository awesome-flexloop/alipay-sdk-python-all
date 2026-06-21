#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AntlescenterFileDTO import AntlescenterFileDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossAntlescenterPartcontractreviewApplyModel(AlipayModel):
    audit_url: Optional[str] = None
    audit_work_no: Optional[str] = None
    company_list: Optional[str] = None
    contract_no: Optional[str] = None
    other_contract_file_addr: Optional[AntlescenterFileDTO] = None
    tenant: Optional[str] = None
