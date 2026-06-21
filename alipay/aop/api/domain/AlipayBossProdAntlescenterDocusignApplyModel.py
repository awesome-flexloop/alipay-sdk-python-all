#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApprovalFlowInfoDTO import ApprovalFlowInfoDTO
from alipay.aop.api.domain.ContractInformationVo import ContractInformationVo
from alipay.aop.api.domain.CreateESignTaskFileVO import CreateESignTaskFileVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntlescenterDocusignApplyModel(AlipayModel):
    applicant: Optional[str] = None
    application_id: Optional[str] = None
    application_system: Optional[str] = None
    application_time: Optional[str] = None
    approval_flow_info_list: Optional[List[ApprovalFlowInfoDTO]] = None
    contract_id: Optional[str] = None
    contract_information: Optional[ContractInformationVo] = None
    contract_version: Optional[str] = None
    hash_value: Optional[str] = None
    ip_role_id: Optional[str] = None
    region_code: Optional[str] = None
    sign_file_list: Optional[List[CreateESignTaskFileVO]] = None
    source_sys_url: Optional[str] = None
    tnt_inst_id: Optional[str] = None
