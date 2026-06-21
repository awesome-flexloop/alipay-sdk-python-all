#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApprovalFlowInfo import ApprovalFlowInfo
from alipay.aop.api.domain.CarbonCopies import CarbonCopies
from alipay.aop.api.domain.ContractInformation import ContractInformation
from alipay.aop.api.domain.CreateESignTaskFileVO import CreateESignTaskFileVO
from alipay.aop.api.domain.MultiSignerAndTabVosDTO import MultiSignerAndTabVosDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntlescenterDocusignmultiCreateModel(AlipayModel):
    applicant: Optional[str] = None
    applicant_real_name: Optional[str] = None
    application_id: Optional[str] = None
    application_system: Optional[str] = None
    application_time: Optional[str] = None
    approval_flow_info_list: Optional[List[ApprovalFlowInfo]] = None
    attachement_file_list: Optional[List[CreateESignTaskFileVO]] = None
    business_line_code: Optional[str] = None
    carbon_copies: Optional[List[CarbonCopies]] = None
    contract_id: Optional[str] = None
    contract_information: Optional[ContractInformation] = None
    contract_version: Optional[str] = None
    description: Optional[str] = None
    flow_id: Optional[str] = None
    hash_value: Optional[str] = None
    is_test: Optional[str] = None
    multi_signer_and_tab_vos_dto_list: Optional[List[MultiSignerAndTabVosDTO]] = None
    region_code: Optional[str] = None
    scene_code: Optional[str] = None
    sign_file_list: Optional[List[CreateESignTaskFileVO]] = None
    source_sys_url: Optional[str] = None
    tenant: Optional[str] = None
    tnt_inst_id: Optional[str] = None
